async def talyesins_warlocks(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    card = primary_player.get_card_in_hand(int(game_update_string[2]))
    if card is None:
        return None
    if card.check_for_a_trait("Warrior", primary_player.etekh_trait):
        primary_player.discard_card_from_hand(int(game_update_string[2]))
        planet_pos, unit_pos = self.action_object.position_of_actioned_card
        primary_player.ready_given_pos(planet_pos, unit_pos)
        primary_player.reset_aiming_reticle_in_play(planet_pos, unit_pos)
        self.mask_jain_zar_check_actions(primary_player, secondary_player)
        self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card does not have Warrior trait.")
