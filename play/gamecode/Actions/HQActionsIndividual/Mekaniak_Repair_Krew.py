async def mekaniak_repair_krew(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.get_card_type_given_pos(-2, unit_pos) == "Support":
            if primary_player.get_faction_given_pos(-2, unit_pos) == "Orks":
                primary_player.ready_given_pos(-2, unit_pos)
                primary_player.assign_damage_to_pos(self.action_object.position_of_actioned_card[0],
                                                    self.action_object.position_of_actioned_card[1], 1,
                                                    by_enemy_unit=False)
                self.mask_jain_zar_check_actions(primary_player, secondary_player)
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an Orks support.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an Orks support.")
