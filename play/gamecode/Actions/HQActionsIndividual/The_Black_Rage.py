async def the_black_rage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if primary_player.get_faction_given_pos(planet_pos, unit_pos) == "Space Marines":
                primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOG")
                primary_player.increase_health_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOG")
                primary_player.increase_retaliate_given_pos_eop(planet_pos, unit_pos, 1)
                primary_player.headquarters[unit_pos].sacrifice_end_of_phase = True
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Card is not a Space Marines army unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Card is not an army unit.")
