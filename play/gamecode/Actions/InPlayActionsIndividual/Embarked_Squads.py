async def embarked_squads(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Vehicle") and not \
                    primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Upgrade"):
                can_continue = True
                possible_interrupts = []
                if player_owning_card.name_player == primary_player.name_player:
                    possible_interrupts = secondary_player.intercept_check()
                if player_owning_card.name_player == secondary_player.name_player:
                    possible_interrupts = secondary_player.interrupt_cancel_target_check(
                        planet_pos, unit_pos, intercept_possible=True, event=True)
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
                    primary_player.get_card_given_pos(planet_pos, unit_pos).embarked_squads_active = True
                    primary_player.get_card_given_pos(planet_pos, unit_pos).extra_traits_eor += "Upgrade. Transport."
                    await self.send_update_message(primary_player.get_card_given_pos(planet_pos, unit_pos).name +
                                                   "gained the Embarked Squads effect!")
                    primary_player.reset_all_aiming_reticles_play_hq()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Unit has forbidden traits.")
