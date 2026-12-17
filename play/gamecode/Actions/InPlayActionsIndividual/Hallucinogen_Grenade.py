async def hallucinogen_grenade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if secondary_player.get_number() == game_update_string[1]:
        if planet_pos == self.action_object.misc_target_planet:
            if not secondary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                if secondary_player.get_ready_given_pos(planet_pos, unit_pos):
                    can_continue = True
                    possible_interrupts = []
                    if player_owning_card.name_player == primary_player.name_player:
                        possible_interrupts = secondary_player.intercept_check()
                    if player_owning_card.name_player == secondary_player.name_player:
                        possible_interrupts = secondary_player.interrupt_cancel_target_check(
                            planet_pos, unit_pos, intercept_possible=True)
                        if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                            can_continue = False
                            await self.send_update_message("Immune to enemy card abilities.")
                    if possible_interrupts and can_continue:
                        can_continue = False
                        await self.send_update_message("Some sort of interrupt may be used.")
                        self.choices_available = possible_interrupts
                        self.choices_available.insert(0, "No Interrupt")
                        self.name_player_making_choices = secondary_player.name_player
                        self.choice_context = "Interrupt Effect?"
                        self.nullified_card_name = self.action_object.action_chosen
                        self.cost_card_nullified = 0
                        self.nullify_string = "/".join(game_update_string)
                        self.first_player_nullified = primary_player.name_player
                        self.nullify_context = "In Play Action"
                    if can_continue:
                        self.queue_special_damage_begins_sound()
                        secondary_player.exhaust_given_pos(planet_pos, unit_pos, card_effect=True)
                        atk = secondary_player.get_card_given_pos(planet_pos, unit_pos).attack
                        secondary_player.assign_damage_to_pos(planet_pos, unit_pos, atk, by_enemy_unit=False)
                        self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is an Elite unit.")
