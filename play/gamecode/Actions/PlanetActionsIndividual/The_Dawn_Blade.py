async def the_dawn_blade(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.misc_target_choice == "Move":
        if self.action_object.chosen_first_card:
            planet_pos, unit_pos = self.action_object.misc_target_unit
            if not secondary_player.check_for_warlord(chosen_planet):
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                primary_player.cards_in_reserve[planet_pos][unit_pos].aiming_reticle_color = None
                primary_player.cards_in_reserve[chosen_planet].append(
                    primary_player.cards_in_reserve[planet_pos][unit_pos]
                )
                del primary_player.cards_in_reserve[planet_pos][unit_pos]
                self.action_cleanup()
