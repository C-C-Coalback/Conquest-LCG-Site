async def brutal_cunning(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.number:
            if primary_player.check_if_faction_given_pos(planet_pos, unit_pos, "Orks", own_event=True):
                if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
                    dmg = primary_player.get_damage_given_pos(planet_pos, unit_pos)
                    if dmg > 0:
                        if dmg == 1:
                            self.action_object.misc_counter = 1
                        primary_player.remove_damage_from_pos(planet_pos, unit_pos, self.action_object.misc_counter)
                        self.action_object.chosen_first_card = True
                        self.action_object.misc_target_planet = planet_pos
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an Orks unit.")
    elif planet_pos == self.action_object.misc_target_planet:
        if game_update_string[1] == "1":
            player_being_hit = self.p1
        else:
            player_being_hit = self.p2
        if player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if not player_being_hit.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                can_continue = True
                possible_interrupts = []
                if player_owning_card.name_player == secondary_player.name_player:
                    possible_interrupts = secondary_player.interrupt_cancel_target_check(
                        planet_pos, unit_pos, event=True)
                    if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                        can_continue = False
                        await self.send_update_message("Immune to enemy card abilities.")
                    elif secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
                        can_continue = False
                        await self.send_update_message("Immune to enemy events.")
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
                    self.nullify_context = "Event Action"
                if can_continue:
                    damage = player_being_hit.get_damage_given_pos(planet_pos, unit_pos)
                    self.queue_special_damage_begins_sound()
                    player_being_hit.set_damage_given_pos(planet_pos, unit_pos, damage + self.action_object.misc_counter)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is an Elite unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
