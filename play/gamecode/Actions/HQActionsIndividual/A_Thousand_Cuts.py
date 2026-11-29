async def a_thousand_cuts(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    can_continue = True
    if player_owning_card.headquarters[unit_pos].get_card_type() == "Army":
        if not player_owning_card.check_for_trait_given_pos(-2, unit_pos, "Elite"):
            if player_owning_card.name_player == secondary_player.name_player:
                possible_interrupts = secondary_player.interrupt_cancel_target_check(-2, unit_pos, event=True)
                if secondary_player.get_immune_to_enemy_events(-2, unit_pos, power=True):
                    can_continue = False
                    await self.send_update_message("Immune to enemy events.")
                elif possible_interrupts:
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
                player_owning_card.assign_damage_to_pos(-2, unit_pos, 1, by_enemy_unit=False)
                primary_player.shuffle_deck()
                primary_player.aiming_reticle_coords_hand = None
                await primary_player.dark_eldar_event_played()
                primary_player.torture_event_played("A Thousand Cuts")
                primary_player.resolve_played_any_event()
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is an Elite unit.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
